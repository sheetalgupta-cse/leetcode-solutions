class Solution:
    def kWeakestRows(self, mat, k):
        rows = []
        for i in range(len(mat)):
            count = sum(mat[i])
            rows.append([count, i])
        n = len(rows)
        for i in range(n):
            min_index = i
            for j in range(i + 1, n):
                if rows[j] < rows[min_index]:
                    min_index = j
            rows[i], rows[min_index] = rows[min_index], rows[i]
        result = []
        for i in range(k):
            result.append(rows[i][1])
        return result