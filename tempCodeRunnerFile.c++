
vector<vector<int>> floodfill(vector<vector<int>>&image,int sr,int sc,int newColor){
    if(image[sr][sc]==newColor){
        return image;
    }
    int oldColor=image[sr][sc];
    dfs(image,sr,sc,oldColor,newColor);
    return image;
}
int main(){
    vector<vector<int>>image={
        {1,1,1},
        {1,1,0},
        {1,0,1}
    };
    floodfill(image,1,1,3);
    for(int i=0;i<image.size();i++){
        for(int j=0;j<=image[0].size();j++){
            cout<<image[i][j]<<" ";
        