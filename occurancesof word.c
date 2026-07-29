#include <stdio.h>
#include <string.h>
#include <ctype.h>

void toLowerCase(char str[]) {
    for (int i = 0; str[i]; i++) {
        str[i] = tolower(str[i]);  // convert each char to lowercase
    }
}

int main() {
    char text[500], word[50];
    int count = 0;

    printf("Enter a text:\n");
    fgets(text, sizeof(text), stdin);

    printf("Enter the word to count: ");
    scanf("%s", word);

    // convert word to lowercase once
    toLowerCase(word);

    char *token = strtok(text, " \n");

    while (token != NULL) {
        toLowerCase(token);  // convert each token to lowercase before compare
        if (strcmp(token, word) == 0) {
            count++;
        }
        token = strtok(NULL, " \n");
    }

    printf("The word '%s' occurred %d times.\n", word, count);
    return 0;
}
