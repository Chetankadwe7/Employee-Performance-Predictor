import src.data_generation as data_generation
import src.preprocessing as preprocessing
import src.analysis as analysis
import src.train as train
import src.evaluate as evaluate
import src.predict as predict

data_generation.run()
preprocessing.run()
analysis.run()
train.run()
evaluate.run()
predict.run()

print("🚀 Project completed successfully")