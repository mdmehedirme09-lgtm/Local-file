#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    void dfs(vector<vector<int>>& image, int i, int j, int newColor, int orgColor) {
        if(i < 0 || j < 0 || i >= image.size() || j >= image[0].size() || 
           image[i][j] == newColor || image[i][j] != orgColor) {
            return;
        }
        
        image[i][j] = newColor;
        
        dfs(image, i-1, j, newColor, orgColor); // top
        dfs(image, i, j+1, newColor, orgColor); // right
        dfs(image, i+1, j, newColor, orgColor); // bottom
        dfs(image, i, j-1, newColor, orgColor); // left
    }
    
    vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int color) {
        dfs(image, sr, sc, color, image[sr][sc]);
        return image;
    }
};

// Helper function to print the image
void printImage(const vector<vector<int>>& image) {
    for(const auto& row : image) {
        for(int pixel : row) {
            cout << pixel << " ";
        }
        cout << endl;
    }
}

int main() {
    Solution solution;
    
    // Example test case
    vector<vector<int>> image = {
        {1, 1, 1},
        {1, 1, 0},
        {1, 0, 1}
    };
    
    cout << "Original Image:" << endl;
    printImage(image);
    
    int sr = 1, sc = 1, newColor = 2;
    vector<vector<int>> result = solution.floodFill(image, sr, sc, newColor);
    
    cout << "\nAfter Flood Fill starting at (" << sr << ", " << sc 
         << ") with color " << newColor << ":" << endl;
    printImage(result);
    
    return 0;
}