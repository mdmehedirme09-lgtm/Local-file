#include <stdio.h>
#include <string.h>
#include <ctype.h>  // for tolower()

// Function to check if a character is a vowel
int isVowel(char ch) {
    ch = tolower(ch);  // Convert to lowercase for easy comparison
    return (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u');
}

int main() {
    char str[1000];  // Input string
    char result[1000];  // Result string without vowels
    int i, j = 0;

    // Input string from user
    printf("Enter a string: ");
    fgets(str, sizeof(str), stdin);

    // Remove newline from fgets if present
    //str[strcspn(str, "\n")] = '\0';

    // Traverse each character in the string
    for (i = 0; str[i] != '\0'; i++) {
        // If it's NOT a vowel, copy it to result
        if (!isVowel(str[i])) {
            result[j++] = str[i];
        }
    }

    // Null-terminate the result string
    result[j] = '\0';

    // Output the result
    printf("String after removing vowels: %s\n", result);

    return 0;
}
