# AI Ticket Classification

An AI-powered system for automatically classifying support tickets into categories and priority levels based on their text content using machine learning.

## Features

- **Text Preprocessing**: Cleans and normalizes ticket text data
- **Category Classification**: Predicts ticket categories using SVM with TF-IDF features
- **Priority Classification**: Predicts ticket priority using Logistic Regression
- **Model Evaluation**: Comprehensive evaluation metrics and confusion matrices
- **Prediction API**: Command-line interface for making predictions on new tickets

## Requirements

- Python 3.7+
- pandas
- scikit-learn
- numpy

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd AI_TICKET_Project
```

2. Install dependencies:
```bash
pip install pandas scikit-learn
```

## Project Structure

```
AI_TICKET_Project/
├── data/
│   ├── raw/
│   │   └── final_dataset_utf8.csv    # Raw ticket dataset
│   └── processed/
│       └── cleaned_dataset.csv       # Preprocessed dataset
├── models/                           # Trained models and encoders
│   ├── tfidf_vectorizer.pkl
│   ├── category_model.pkl
│   ├── category_encoder.pkl
│   ├── priority_model.pkl
│   └── priority_encoder.pkl
├── src/
│   ├── preprocessing.py              # Data cleaning and preprocessing
│   ├── train.py                      # Model training script
│   ├── evaluate.py                   # Model evaluation script
│   └── predict.py                    # Prediction interface
└── README.md
```

## Usage

### Training Models

Run the training script to build the classification models:

```bash
python src/train.py
```

This will:
- Load and preprocess the raw dataset
- Train TF-IDF vectorizer
- Train category classification model (SVM)
- Train priority classification model (Logistic Regression)
- Save all models and encoders to the `models/` directory

### Evaluating Models

Evaluate the trained models on the dataset:

```bash
python src/evaluate.py
```

This displays accuracy, classification reports, and confusion matrices for both category and priority predictions.

### Making Predictions

Predict category and priority for new ticket text:

```bash
python src/predict.py
```

Enter ticket text when prompted to get predictions.

## Dataset Format

The raw dataset should be a CSV file with the following columns:
- `SNO`: Serial number (dropped during preprocessing)
- `text`: Ticket description text
- `category`: Ticket category label
- `priority`: Ticket priority label

## Model Details

- **Text Vectorization**: TF-IDF with max 15,000 features, unigrams and bigrams
- **Category Model**: Support Vector Machine with RBF kernel and balanced class weights
- **Priority Model**: Logistic Regression with maximum 1,000 iterations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.