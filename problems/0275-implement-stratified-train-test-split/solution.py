import numpy as np

def stratified_train_test_split(X, y, test_size, random_seed=None):
    """
    Split data into train and test sets while maintaining class proportions.
    
    Args:
        X: Feature matrix of shape (n_samples, n_features)
        y: Label vector of shape (n_samples,)
        test_size: Proportion of data for test set (0 < test_size < 1)
        random_seed: Random seed for reproducibility
    
    Returns:
        X_train, X_test, y_train, y_test
    """
    np.random.seed(random_seed)
    train_indices = []
    test_indices = []

    labels = np.unique(y)
    for label in labels:
        idx = np.where(y == label)[0] # add indices for a specific label
        np.random.shuffle(idx)
        n_test = int(len(idx) * test_size)

        test_idx = idx[:n_test]
        train_idx = idx[n_test:]

        test_indices.extend(test_idx)
        train_indices.extend(train_idx)

    return X[train_indices], X[test_indices], y[train_indices], y[test_indices]


