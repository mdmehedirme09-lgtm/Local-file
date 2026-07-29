#include <stdio.h>

int main() {
    char str[500];  // Original string
    char result[1000];  // Result string (can be up to twice as long)
    int i, j;

    // Input string
    printf("Enter a string: ");
    fgets(str, sizeof(str), stdin);

    // Process each character
    i = 0;  // Index for original string
    j = 0;  // Index for result string

    while (str[i] != '\0') {
        if (str[i] == ' ') {
            // Replace single space with double spaces
            result[j] = ' ';
            j++;
            result[j] = ' ';
            j++;
        } else {
            // Copy character as is
            result[j] = str[i];
            j++;
        }
        i++;
    }

    // Add null terminator to result string
    result[j] = '\0';

    // Display the result
    printf("Original string: %s", str);
    printf("Modified string: %s", result);

    return 0;
}
