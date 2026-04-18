import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if not seqs:
        return np.array([])
    if max_len is None:
     maxi=0
     for i in range(len(seqs)):
         j=len(seqs[i])
         maxi=max(maxi,j)
     max_len=maxi

    for j in range(len(seqs)):
        while len(seqs[j])<max_len:
            seqs[j].append(pad_value)

        if len(seqs[j])>max_len:
            seqs[j]=seqs[j][:max_len]
    # Your code here
    return np.array(seqs, dtype=float)