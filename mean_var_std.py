import numpy as np

def calculate(list_numbers):
    # Verifica se a lista tem exatamente 9 elementos
    if len(list_numbers) != 9:
        raise ValueError("A lista deve conter nove números")

    # Converte a lista em uma matriz 3x3 do NumPy
    matrix = np.array(list_numbers).reshape(3, 3)

    # Cria o dicionário de resultados
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),  # média por coluna
            matrix.mean(axis=1).tolist(),  # média por linha
            matrix.mean().item()           # média total (número único)
        ],
        'variance': [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            matrix.var().item()
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),
            matrix.std(axis=1).tolist(),
            matrix.std().item()
        ],
        'max': [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            matrix.max().item()
        ],
        'min': [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            matrix.min().item()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            matrix.sum().item()
        ]
    }

    return calculations
