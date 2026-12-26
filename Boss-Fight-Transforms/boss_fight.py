import math as ma 

from mini_matrix import Matrix

def apply_transforms(point, operations):
    result = Matrix([[point[0]],[point[1]], [1]])
    m_finally = Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    
    for op in operations:
        if op [0] == 'rotate':
            m_current = Matrix(get_rotation_3x3(op[1]))
            print(m_current)
        elif op [0] == 'scale':
            m_current = Matrix(get_scale_3x3(op[1]))
            print(m_current)
        elif op [0] == 'translation':
            m_current = Matrix(get_translation_3x3(op[1][0],op[1][1]))
            print(m_current)
        else:
            raise ValueError (f'Unknown operation: {op[0]} ')
        m_finally = m_current.multiply( m_finally )
    
    result_finally = m_finally.multiply( result )
    return (result_finally.matrix1[0][0], result_finally.matrix1[1][0] )
    
def get_rotation_3x3(angle_deg):
    theta = ma.radians(angle_deg)
    result_N = [[0,0,0],[0,0,0],[0,0,0]]
    result_N[0] = [ma.cos(theta), -ma.sin(theta), 0]
    result_N[1] = [ma.sin(theta), ma.cos(theta), 0]
    result_N[2] = [0, 0, 1]
    return result_N

def get_scale_3x3(scale_factor):
    result = [[scale_factor, 0, 0], [0, scale_factor, 0], [0, 0, 1]]
    return result

def get_translation_3x3(tx, ty):
    result = [[1, 0, tx], [0, 1, ty], [0, 0, 1]]
    return result


if __name__ == '__main__':
    print(apply_transforms((3,4),[('rotate',90),('scale',2),('translation',(1,2))]))
