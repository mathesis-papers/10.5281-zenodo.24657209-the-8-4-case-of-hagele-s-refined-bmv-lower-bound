"""Exact word-coefficient and Gram-matrix checks for the (8,4) trace identity."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def representative(word):
    return min(direction[index:] + direction[:index]
               for direction in (word, word[::-1])
               for index in range(len(word)))


def word_vectors():
    vectors = []
    for total in (4, 3):
        vectors.append(['a' * first + 'b' + 'a' * second + 'b'
                        + 'a' * (total - first - second)
                        for first in range(total + 1)
                        for second in range(total - first + 1)])
    vectors.append(['a' * first + 'b' + 'a' * (4 - first) for first in range(5)])
    return vectors


def psd_rank(matrix):
    """Use rational Schur complements, including the zero-pivot case."""
    reduced = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    while reduced:
        pivot = reduced[0][0]
        require(pivot >= 0, 'negative Schur pivot')
        if pivot == 0:
            require(all(value == 0 for value in reduced[0]), 'nonzero row at zero pivot')
            reduced = [row[1:] for row in reduced[1:]]
        else:
            rank += 1
            reduced = [[row[column] - row[0] * reduced[0][column] / pivot
                        for column in range(1, len(row))] for row in reduced[1:]]
    return rank


def main():
    matrices = json.loads(Path(__file__).with_name('certificate.json').read_text())['gram_matrices']
    require(len(matrices) == 3, 'expected three Gram matrices')
    ordered = Counter()
    for positions in combinations(range(12), 4):
        word = ''.join('b' if index in positions else 'a' for index in range(12))
        ordered[representative(word)] += 1
    shifted = Counter()
    for binary in product((0, 1), repeat=4):
        word = ''.join('b' + 'a' * (2 + binary[(index + 1) % 4] - binary[index])
                       for index in range(4))
        shifted[representative(word)] += 1
    require((sum(ordered.values()), sum(shifted.values()), len(ordered)) == (495, 16, 29),
            'unexpected finite domains')
    require(set(shifted) <= set(ordered), 'comparator has wrong bidegree')
    right = Counter()
    ranks = []
    for matrix, vector, weight in zip(matrices, word_vectors(), ('', 'a', 'b')):
        size = len(vector)
        require(len(matrix) == size and all(len(row) == size for row in matrix),
                'inconsistent Gram matrix dimensions')
        require(all(type(value) is int for row in matrix for value in row), 'expected integer entries')
        require(all(matrix[row][col] == matrix[col][row]
                    for row in range(size) for col in range(size)), 'nonsymmetric matrix')
        ranks.append(psd_rank(matrix))
        for row, first in enumerate(vector):
            for col, second in enumerate(vector):
                word = representative(first[::-1] + weight + second + weight)
                require(word in ordered, 'Gram term has wrong bidegree')
                right[word] += 3 * matrix[row][col]
    for word in ordered:
        require(16000 * ordered[word] - 495000 * shifted[word] == right[word],
                f'coefficient mismatch for {word}')
    print(f'Trace identity: {sum(ordered.values())} ordered words, {sum(shifted.values())} binary terms, '
          f'{len(ordered)} dihedral classes; all coefficients agree.')
    print('Positive semidefinite Gram matrices: sizes 15, 10, 5; exact ranks '
          + ', '.join(map(str, ranks)) + '.')


if __name__ == '__main__':
    main()
