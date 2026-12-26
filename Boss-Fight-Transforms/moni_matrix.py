class Matrix: 
    
    def __init__(self,matrix1):
        self.matrix1=matrix1

    def multiply(self,other_matrix):
        c=[[0 for _ in range(len(other_matrix.matrix1[0]))] for _ in range(len(self.matrix1))]
        if len(self.matrix1[0])==len(other_matrix.matrix1):
            for x in range(len(self.matrix1)):
                for y in range(len(other_matrix.matrix1[0])):
                    z=0
                    for k in range(len(self.matrix1[0])):
                        z=z+(self.matrix1[x][k]*other_matrix.matrix1[k][y])
                    c[x][y]=z
            return Matrix(c)
        else:
            print('Error: matrix dimensions do not match')
    
    def __str__(self):
        return f'Your matrix => {self.matrix1}'
