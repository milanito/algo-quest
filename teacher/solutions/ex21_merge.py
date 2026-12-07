def merge(A, B):
    result = []
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] <= B[j]:
            result.append(A[i])
            i = i + 1
        else:
            result.append(B[j])
            j = j + 1
    while i < len(A):
        result.append(A[i])
        i = i + 1
    while j < len(B):
        result.append(B[j])
        j = j + 1
    return result


def merge_unique(A, B):
    result = []
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            result.append(A[i])
            i = i + 1
        elif A[i] > B[j]:
            result.append(B[j])
            j = j + 1
        else:
            result.append(A[i])
            i = i + 1
            j = j + 1
    while i < len(A):
        result.append(A[i])
        i = i + 1
    while j < len(B):
        result.append(B[j])
        j = j + 1
    return result


def common(A, B):
    result = []
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            i = i + 1
        elif A[i] > B[j]:
            j = j + 1
        else:
            result.append(A[i])
            i = i + 1
            j = j + 1
    return result


def merge_three(A, B, C):
    return merge(merge(A, B), C)
