#include <stdio.h>
#include <limits.h>  // For INT_MIN

int main() {
    int n;
    printf("Enter number of elements: ");
    scanf("%d", &n);

    if (n < 2) {
        printf("At least 2 elements required.\n");
        return 1;
    }

    int arr[n];
    printf("Enter %d elements:\n", n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }

    int first = INT_MIN, second = INT_MIN;

    for (int i = 0; i < n; i++) {
        if (arr[i] > first) {
            second = first;   // Update second before first
            first = arr[i];
        } else if (arr[i] > second && arr[i] != first) {
            second = arr[i];  // Update second if it's not equal to first
        }
    }

    if (second == INT_MIN) {
        printf("No second largest element found (all elements are same or invalid).\n");
    } else {
        printf("Second largest element: %d\n", second);
    }

    return 0;
}
