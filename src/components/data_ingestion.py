import os
import sys
from src.exception import CustomException
from src.logger import logging
from sklearn.model_selection import train_test_split
from dataclasses import dataclass

import pandas as pd
from src.components.data_transformation import DataTransformation
from src.components.model_trainer import ModelTrainer

@dataclass
class DataIngestionConfig:
    # Set up default artifact paths
    train_data_path: str = os.path.join('artifact', "train.csv")
    test_data_path: str = os.path.join('artifact', "test.csv")
    raw_data_path: str = os.path.join('artifact', "data.csv")

class DataIngestion:
    def __init__(self):
        # Fixed typo: changed ingestion_confid to ingestion_config
        self.ingestion_config = DataIngestionConfig()

    def initialize_data_ingestion(self):
        logging.info("Entered the data ingestion method or component")
        try:
            # Reading the dataset
            project_root = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            dataset_path = os.path.join(project_root, "notebook", "StudentsPerformance.csv")
            df = pd.read_csv(dataset_path)
            logging.info("Read the dataset as DataFrame")
            
            # Create the artifact directory if it doesn't exist
            os.makedirs(os.path.dirname(self.ingestion_config.train_data_path), exist_ok=True)
            
            # Save the raw data
            df.to_csv(self.ingestion_config.raw_data_path, index=False, header=True)
            
            logging.info("Train-test split initiated")
            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)
            
            # Save train and test sets
            train_set.to_csv(self.ingestion_config.train_data_path, index=False, header=True)
            test_set.to_csv(self.ingestion_config.test_data_path, index=False, header=True)
            
            logging.info("Ingestion of the data is completed")

            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path
            )
        except Exception as e:
            raise CustomException(e, sys)
        
if __name__ == "__main__":
    # 1. Ingest Data
    obj = DataIngestion()
    train_data_path, test_data_path = obj.initialize_data_ingestion()
    
    # 2. Transform Data
    # Note: Ensure initiate_data_transformation is built to accept file paths, 
    # reads them internally, and handles the preprocessing steps.
    data_transformation = DataTransformation()
    train_arr, test_arr, _ = data_transformation.initiate_data_transformation(
        train_data_path, test_data_path
    )

    # 3. Train Model
    model_trainer = ModelTrainer()
    model_trainer.initiate_model_trainer(train_arr, test_arr)