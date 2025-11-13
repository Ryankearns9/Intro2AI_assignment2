import robby
#import numpy as np
from utils import *
import random
import math
import os
POSSIBLE_ACTIONS = ["MoveNorth", "MoveSouth", "MoveEast", "MoveWest", "StayPut", "PickUpCan", "MoveRandom"]
rw = robby.World(10, 10)
rw.graphicsOff()
punishmentVal = -5 #Determined from wall value
rewardVal=10 #Determined from can value
globalSteps = 200 #Default value



def sortByFitness(genomes):
    tuples = [(fitness(g), g) for g in genomes]
    tuples.sort()
    sortedFitnessValues = [f for (f, g) in tuples]
    sortedGenomes = [g for (f, g) in tuples]
    return sortedGenomes, sortedFitnessValues


def randomGenome(length):
    """
    :param length:
    :return: string, random integers between 0 and 6 inclusive
    """

    """Your Code Here"""
    numberChoices = 7
    outputList = []
    
    for idx in range(length):
        outputList.append(random.randint(0, numberChoices-1))
        
    return ''.join(str(x) for x in outputList)



def makePopulation(size, length):
    """
    :param size - of population:
    :param length - of genome
    :return: list of length size containing genomes of length length
    """


    """Your Code Here"""
    outputList = []
    for idx in range(size):
        outputList.append(randomGenome(length))
        
    return outputList

def fitness(genome, steps=200, init=0.50):
    """

    :param genome: to test
    :param steps: number of steps in the cleaning session
    :param init: amount of cans
    :return:
    """
    if type(genome) is not str or len(genome) != 243:
        raise Exception("strategy is not a string of length 243")
    for char in genome:
        if char not in "0123456":
            raise Exception("strategy contains a bad character: '%s'" % char)
    if type(steps) is not int or steps < 1:
        raise Exception("steps must be an integer > 0")
    if type(init) is str:
        # init is a config file
        rw.load(init)
    elif type(init) in [int, float] and 0 <= init <= 1:
        # init is a can density
        rw.goto(0, 0)
        rw.distributeCans(init)
    else:
        raise Exception("invalid initial configuration")

    
    rw.graphicsOff(message="")
    cycles2simulate = 25

    for currCycle in range(cycles2simulate):
        avgRwd = 0
        reward = 0
        
        #Redistribute
        if type(init) is str:
            # init is a config file
            rw.load(init)
        elif type(init) in [int, float] and 0 <= init <= 1:
            # init is a can density
            rw.goto(0, 0)
            rw.distributeCans(init)
        
        for step in range(steps):

            currCode = rw.getPerceptCode()
            fitnessModifier = rw.performAction(POSSIBLE_ACTIONS[int(genome[currCode])])
            reward+=fitnessModifier
            
        avgRwd+=reward/cycles2simulate
        
            
    return reward
        

def evaluateFitness(population):
    """
    :param population:
    :return: a pair of values: the average fitness of the population as a whole and the fitness of the best individual
    in the population.
    """
    fitList = []
    mean = lambda x: sum(x)/len(x)
    
    tuples = [(fitness(g), g) for g in population]
    tuples.sort()
    sortedFitnessValues = [f for (f, g) in tuples]
    sortedGenomes = [g for (f, g) in tuples]
    
    
        
    return (mean(sortedFitnessValues),sortedFitnessValues[-1],sortedGenomes)


def crossover(genome1, genome2):
    """
    :param genome1:
    :param genome2:
    :return: two new genomes produced by crossing over the given genomes at a random crossover point.
    """
    genomeLength = min([len(genome1),len(genome2)]) #Incase there are different lengths
    crossoverPoint = random.randint(1, genomeLength-2) #We need at least one gene of both
    
    output1 = ''
    output2 = ''
    
    #Pre-cross
    output1+=genome1[0:crossoverPoint]
    output2+=genome2[0:crossoverPoint]
    
    #PostCross
    output1+=genome2[crossoverPoint:]
    output2+=genome1[crossoverPoint:]

    return (output1,output2)


def mutate(genome, mutationRate):
    """
    :param genome:
    :param mutationRate:
    :return: a new mutated version of the given genome.
    """
    outputGenome = ''
    
    for gene in genome:
        possible_genes = [0,1,2,3,4,5,6]
        performMutation = (random.uniform(0, 1) <= mutationRate)
        if performMutation:
            possible_genes.pop(int(gene))
            gene = str(random.choice(possible_genes))
        outputGenome+=gene
    
    return outputGenome

def selectPair(population):
    """

    :param population:
    :return: two genomes from the given population using fitness-proportionate selection.
    This function should use RankSelection,
    """
    theseWeights = []
    idx = [f for f in range(len(population))]
    
    return (weightedChoice(population,idx),weightedChoice(population,idx))
    
def crossoverPopulation(population, crossoverRate):
    #Go through and do the crossovers
    newPopulation=[]
    for genomeIdx in range(math.ceil(len(population[:])/2)):
        performCrossover = (random.uniform(0, 1) <= crossoverRate)
        parent1,parent2 = selectPair(population)
        if performCrossover:
           child1,child2 = crossover(parent1,parent2)
        else:
            child1 = parent1
            child2 = parent2
        newPopulation.append(child1)
        newPopulation.append(child2)
        
    return newPopulation


def runGA(populationSize, crossoverRate, mutationRate, logFile=""):
    """

    :param populationSize: :param crossoverRate: :param mutationRate: :param logFile: :return: xt file in which to
    store the data generated by the GA, for plotting purposes. When the GA terminates, this function should return
    the generation at which the string of all ones was found.is the main GA program, which takes the population size,
    crossover rate (pc), and mutation rate (pm) as parameters. The optional logFile parameter is a string specifying
    the name of a te
    """
    numGenes = 243 #Required for Robby
    generations = 300
    population = []
    writeOutput = logFile != ""
    if writeOutput:
        open(logFile, 'w').close()
    #Generate Population
    for genome in range(populationSize):
        population.append(randomGenome(numGenes))
      
    print("Population size: ", populationSize)
    print("Genome length: ", numGenes)
    for gen in range(generations):
        avgFit,maxFit,population = evaluateFitness(population) #Sorts population
        print("Generation "+ str(gen) + ": average fitness: " + str(avgFit) + ", best fitness: " + str(maxFit))
        
        if gen%10 == 0:
            outputStr = str(gen) + " " + str(avgFit) + " " + str(maxFit) + " " + str(population[-1])
            if writeOutput:
                with open(logFile,'a') as myLog:
                    myLog.write(outputStr + '\n')
                    
            #mutationRate/=2
        
        if maxFit == numGenes*rewardVal:
            break
        
        population = crossoverPopulation(population, crossoverRate)
        for genomeIdx in range(len(population)):
            population[genomeIdx] = mutate(population[genomeIdx], mutationRate)
        
        
    if writeOutput:
        print("Results saved in file " , logFile)


def test_FitnessFunction():
    f = fitness(rw.strategyM)
    print("Fitness for StrategyM : {0}".format(f))



#test_FitnessFunction()

runGA(1000, 1, 0.005,"bestStrategy.txt")
