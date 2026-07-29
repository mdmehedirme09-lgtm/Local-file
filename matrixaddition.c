#include <stdio.h>

#define ROWS 3
#define COLS 3

int main() {
    int mat1[ROWS][COLS], mat2[ROWS][COLS], sum[ROWS][COLS];
    int *p1, *p2, *p3;  // Pointers to traverse matrices
    int total = ROWS * COLS;
    int i;

    // Input first matrix
    printf("Enter elements of first matrix (%dx%d):\n", ROWS, COLS);
    p1 = &mat1[0][0];  // Point to first element
    for (i = 0; i < total; i++) {
        scanf("%d", p1 + i);
    }

    // Input second matrix
    printf("Enter elements of second matrix (%dx%d):\n", ROWS, COLS);
    p2 = &mat2[0][0];
    for (i = 0; i < total; i++) {
        scanf("%d", p2 + i);
    }

    // Add matrices using pointers
    p1 = &mat1[0][0];
    p2 = &mat2[0][0];
    p3 = &sum[0][0];
    for (i = 0; i < total; i++) {
        *(p3 + i) = *(p1 + i) + *(p2 + i);
    }

    // Display result
    printf("\nSum of matrices:\n");
    p3 = &sum[0][0];
    for (i = 0; i < total; i++) {
        printf("%4d", *(p3 + i));
        if ((i + 1) % COLS == 0)  // Newline after each row
            printf("\n");
    }

    return 0;
}
