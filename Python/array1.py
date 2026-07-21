def add_3d_datasets(dataset1, dataset2):
    result_3d = []
    
    for i in range(len(dataset1)):
        matrix1 = dataset1[i]
        matrix2 = dataset2[i]
        result_2d = []  
        
        for j in range(len(matrix1)):
            row1 = matrix1[j]
            row2 = matrix2[j]
            result_1d = []
            
            for k in range(len(row1)):
                number1 = row1[k]
                number2 = row2[k]
                
                total = number1 + number2
                result_1d.append(total)
                
            result_2d.append(result_1d)
            
        result_3d.append(result_2d)
        
    return result_3d

data_a = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
]

data_b = [
    [[1, 1], [1, 1]],
    [[1, 1], [1, 1]]
]

output = add_3d_datasets(data_a, data_b)
print(output)
