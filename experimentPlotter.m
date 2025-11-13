clear all
close all

%MATLAB Plotter
%User Inputs
testName = './experiment6Logs_pc1_pm00';
%fileBase = 'bestStrategy_pop1000_pc95_pm005.txt';
fileBase = 'run';
num2plot = 5;
subtitleText = "p_m = 0.001 p_c = 0.6";

ourFiles = dir(testName);
ourFileNames = ourFiles.name;
ourFileFolders = ourFiles.folder;

outputMatracies{1} = [];



%Open and save all files
for thisFile = 1:length(ourFiles(:))
    thisFileName = ourFiles(thisFile).name;
    thisFileFolder = ourFiles(thisFile).folder;

    if ~startsWith(thisFileName,fileBase)
        continue
    end
    
    fid = fopen(fullfile(thisFileFolder,thisFileName),'r');
    %output = fscanf(fid,'%u %f %f %u\n');
    output = fscanf(fid,'%u %f %f\n');

    fclose(fid);

    outputMatracies{end+1} = reshape(output,3,length(output)/3);

end

%Grab random outputs
num2plot = length(outputMatracies)-1;
outputIdxs = zeros(1,num2plot);
idx = 2;
num_generations = zeros(num2plot,1);

%figure;
%hold on;
while idx <= num2plot+1
    thisMatrixIdx = idx;%randi([2,length(outputMatracies)],1,1);
    
    %Check if we have seen this idx before
    if any(thisMatrixIdx == outputIdxs)
        outputIdxs(idx) = thisMatrixIdx;
    end

    thisMatrix = outputMatracies{thisMatrixIdx};

    generations = thisMatrix(1,:);
    avgFitness = thisMatrix(2,:);
    maxFitness = thisMatrix(3,:);
    num_generations(idx-1) = length(thisMatrix(3,:));

    %plot(generations,maxFitness)
    %plot(generations,avgFitness)

    idx = idx+1;
end

disp("Average: ");
disp(mean(num_generations));
disp("Median: ");
disp(median(num_generations));
disp("Max: ");
disp(max(num_generations))
disp("Min: ");
disp(min(num_generations));
disp("Std: ");
disp(std(num_generations));
%title("Population Fitness Across Generations")
%subtitle(subtitleText)
%xlabel('Generation')
%ylabel('Fitness')
%legend('Max Fitness','Average Fitness')