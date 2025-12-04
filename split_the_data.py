import splitfolders
input_folder = "S:\\Project\\signatureDetectionFlask\\dataset\\"
#######ration of split is 70%, 20% and 10%
splitfolders.ratio(input_folder, output="split_dataset", 
                   seed=42, ratio=(.7, .2, .1), 
                   group_prefix=None)