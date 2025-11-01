import pandas as pd
import openpyxl
import matplotlib.pyplot as plt

class DataPipeline():

    def __init__ (self, filepath):
        self.filepath = filepath
        self.raw_data = None
        self.cleaned_data = None
        self.transformed_data = None
        self.analysis_results = None
        self.config = None

    def load_data(self, filepath):
        file_extension = filepath.split('.')[-1].lower()
        if file_extension == 'csv':
            self.raw_data = pd.read_csv(filepath)
        elif file_extension == 'json':
            self.raw_data = pd.read_json(filepath)
        elif file_extension == ['xlsx', 'xls']:
            self.raw_data = pd.read_excel(filepath)
        else:
            print(f"Unsupported file extension: {file_extension}")
            
    def clean_data(self, column_name = None, strategy='drop', fill_value=None, remove_duplicates=False):
         if column_name:
            self.cleaned_data = self.raw_data.copy()
            if strategy == 'fill':
                self.cleaned_data[column_name] = self.raw_data[column_name].fillna(fill_value)
            elif strategy == 'drop':
                self.cleaned_data = self.raw_data.dropna()
            elif strategy == 'fill':
                self.cleaned_data = self.raw_data.fillna(fill_value)

    def transform_data(self, operation, **kwargs):
        if operation == 'normalize':
            column = kwargs.get('column')
            self.transformed_data = self.cleaned_data.copy() # Make the copy of the cleaned data
            min_val = self.transformed_data[column].min() 
            max_val = self.transformed_data[column].max()
            self.transformed_data[column] = (self.cleaned_data[column] - min_val) / (max_val - min_val)

        elif operation == 'filter_rows':
            column = kwargs.get('column')
            condition = kwargs.get('condition')
            value = kwargs.get('value')
            
            if condition == '>':
                # First self.cleaned_data is the boolean mask, keeping the filtered rows
                self.transformed_data = self.cleaned_data[ self.cleaned_data[column] > value]
            elif condition == '<':
                self.transformed_data = self.cleaned_data[ self.cleaned_data[column] < value]
            elif condition == '==':
                self.transformed_data = self.cleaned_data[ self.cleaned_data[column] == value]

        elif operation == 'select_columns':
            columns = kwargs.get('columns')
            self.transformed_data = self.cleaned_data[columns]
        
        elif operation == 'add_column':
            self.transformed_data = self.cleaned_data.copy()
            new_column = kwargs.get('new_column')
            col1 = kwargs.get('col1')
            col2 = kwargs.get('col2')
            op_type = kwargs.get('op_type')

            if op_type == 'add':
                self.transformed_data[new_column] = self.transformed_data[col1] + self.transformed_data[col2]
            elif op_type == 'subtract':
                self.transformed_data[new_column] = self.transformed_data[col1] - self.transformed_data[col2]
            elif op_type == 'multiply':
                self.transformed_data[new_column] = self.transformed_data[col1] * self.transformed_data[col2]
            elif op_type == 'divide':
                self.transformed_data[new_column] = self.transformed_data[col1] / self.transformed_data[col2]
        
    
    def analyse_data(self):
        self.analysis_results = {}
        self.analysis_results['shape'] = self.transformed_data.shape
        self.analysis_results['statistics'] = self.transformed_data.describe().to_dict()
        self.analysis_results['missing_values'] = self.transformed_data.isnull().sum().to_dict()

    
    def visualise_data(self, chart_type, **kwargs):
        if chart_type == 'line_chart':
            x_column = kwargs.get('x_column')
            y_column = kwargs.get('y_column')
            title = kwargs.get('title')
            plt.plot(self.transformed_data[x_column], self.transformed_data[y_column])
            plt.title(title)
            plt.xlabel(x_column)
            plt.ylabel(y_column)
            plt.show()
        if chart_type == 'bar_chart':
            x_column = kwargs.get('x_column')
            y_column = kwargs.get('y_column')
            title = kwargs.get('title')
            plt.bar(self.transformed_data[x_column], self.transformed_data[y_column])
            plt.title(title)
            plt.xlabel(x_column)
            plt.ylabel(y_column)
            plt.show()

    def run_pipeline(self, config):
        self.load_data(config['filepath'])
        #get the strategy from the config, if not provided, use 'drop'
        self.clean_data(strategy=config.get('clean_strategy', 'drop'))
        # get the operations and relevant kwargs from the config for that operation
        self.transform_data(config['transform_operation'], **config.get('transform_params', {}))

        if config.get('analyse_data', False):
            self.analyse_data()
        
        if config.get('visualise_data', False):
           self.visualise_data(config['chart_type'], **config.get('chart_params', {}))

# After the class ends
if __name__ == '__main__':
    config = {
        'filepath': 'data.csv',
        'clean_strategy': 'drop',
        'transform_operation': 'normalize',
        'transform_kwargs': {'column': 'Age'},
        'analyse_data': True,
        'visualise_data': False
    }
    
    pipeline = DataPipeline('data.csv')
    pipeline.run_pipeline(config)










        
