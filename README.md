# Paddy Disease Research Framework

A structured framework for 5-fold cross-validation experiments on a 37-class unified paddy dataset.

## Structure

- `dataset/all_classes/`: Unified images for 37 classes of diseases, pests, and deficiencies.
- `research/`: Core experimental code.
  - `kfold_train.py`: Main training loop with Stratified K-Fold.
  - `models.py`: CNN architectures (EfficientNet, ResNet, DenseNet).
  - `ensemble.py`: Logic for combining fold-specific models.
  - `metrics.py`: Evaluation and visualization tools.
- `experiments/`: Storage for logs, weights, and per-fold metrics.
- `paper_outputs/`: Final publication-ready results.

## Getting Started

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Training**:
   ```bash
   python research/kfold_train.py
   ```

3. **Evaluate Results**:
   Check `paper_outputs/` for generated confusion matrices and performance tables.

## Classes
The framework supports 37 unified classes covering:
- 13 Diseases
- 15 Pests
- 9 Nutrient Deficiencies
