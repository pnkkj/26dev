# import pandas as pd
# import numpy as np

# n = np.array([[[[1,2,3,9],[1,2,3,0],[1,2,3,0]],[[1,2,3,9],[1,2,3,0],[1,2,3,0]]]])
# print (n)
# print(np.shape(n))
# # a = pd.read_csv("test.csv")

# # b = a[["name", "num"]]
# # print (b)

import numpy as np
import matplotlib.pyplot as plt

# The array provided by the user
data_list = [[[[1,2,3,9],[1,2,3,0],[1,2,3,0]],[[1,2,3,9],[1,2,3,0],[1,2,3,0]]],[[[1,2,3,9],[1,2,3,0],[1,2,3,0]],[[1,2,3,9],[1,2,3,0],[1,2,3,0]]]]
arr_4d = np.array(data_list)
# Shape is (2, 2, 3, 4)

fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(8, 6))

for i in range(2):
    for j in range(2):
        # Select the (i, j)-th 3x4 array slice
        slice_2d = arr_4d[i, j, :, :]
        
        # Display as an image using imshow
        im = axes[i, j].imshow(slice_2d, cmap='gray', vmin=0, vmax=9)
        axes[i, j].set_title(f'Group {i+1}, Image {j+1}')
        axes[i, j].axis('off') # Hide axis ticks for image clarity

# Add a color bar for reference
fig.colorbar(im, ax=axes.ravel().tolist(), orientation='horizontal', fraction=0.05, pad=0.1)
plt.tight_layout()
plt.show()


