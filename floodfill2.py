def dfs(img, x, y, oldColor, newColor):
    if (x < 0 or x >= len(img) or
        y < 0 or y >= len(img[0]) or
        img[x][y] != oldColor):
        return

    # Update the color of the current pixel
    img[x][y] = newColor

    # Recursively visit all 4 connected neighbors
    dfs(img, x + 1, y, oldColor, newColor)
    dfs(img, x - 1, y, oldColor, newColor)
    dfs(img, x, y + 1, oldColor, newColor)
    dfs(img, x, y - 1, oldColor, newColor)


def floodFill(img, sr, sc, newColor):
    
    # If the starting pixel already has the new color,
    # no changes are needed
    if img[sr][sc] == newColor:
        return img

    # Call DFS to start filling from the source pixel
    # Store original color
    oldColor = img[sr][sc]
    dfs(img, sr, sc, oldColor, newColor)

    return img


# Example usage
image=[[1,1,1],
       [1,1,0],
       [1,0,1]]
floodFill(image, 1, 1, 2)
print(image)