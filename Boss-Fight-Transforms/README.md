# Boss Fight Transforms

## Connection to Previous Steps
This standalone project builds on the vector and matrix work from earlier practice steps. It applies a sequence of 2D transformations to a single point using 3x3 homogeneous matrices: rotation, scaling, and translation. The transformations are combined with matrix multiplication and applied to the point as a column vector.

## Features and Concepts Used
- 3x3 rotation matrix from an angle in degrees using math.radians
- 3x3 scaling matrix for uniform scaling
- 3x3 translation matrix for 2D translation
- Homogeneous coordinates for 2D points as [x, y, 1]
- Chaining transformations using matrix multiplication
- Minimal Matrix helper class for 3x3 multiplication
- Operation list processing and validation with ValueError
- Test call in the main block

## File Structure
- boss_fight.py: contains apply_transforms, get_rotation_3x3, get_scale_3x3, get_translation_3x3, and test call
- mini_matrix.py: contains the minimal Matrix class used for 3x3 multiplication

## How to Run
Run the main file directly:

python boss_fight.py
