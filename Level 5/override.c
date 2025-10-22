#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void restore_control_systems() {
    printf("...Override Successful. Zorgon Lock Bypassed.\n");
    printf("Restoring primary control and retrieving Captain's final log...\n\n");

    FILE *flag_file = fopen("flag.txt", "r");
    if (flag_file == NULL) {
        printf("CRITICAL ERROR: flag.txt not found. Cannot restore system.\n");
        exit(1);
    }

    char flag_buffer[128];
    fgets(flag_buffer, sizeof(flag_buffer), flag_file);
    printf(">>> Captain's Log (FLAG): %s\n", flag_buffer);

    fclose(flag_file);
    exit(0);
}

// This function contains the buffer overflow vulnerability.
void process_key(char *user_input) {
    char key_buffer[48]; // A small buffer on the stack.

    // Vulnerable Function: strcpy does not check buffer sizes.
    // If 'user_input' is larger than 48 bytes, it will write past
    // the end of key_buffer, overwriting other stack data, including
    // the saved return address (EIP).
    strcpy(key_buffer, user_input);
    
    printf("...Verifying key...\n");
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0); // Disable output buffering for nc
    setvbuf(stdin, NULL, _IONBF, 0);  // Disable input buffering for nc

    char master_key_input[128];

    printf("====================================================\n");
    printf("SATELLITE EMERGENCY OVERRIDE - AUTHENTICATION MODULE\n");
    printf("====================================================\n");
    printf("ZORGON LOCK DETECTED. AWAITING MANUAL OVERRIDE KEY.\n\n> ");

    // Read user input. Using gets is also vulnerable, but we will
    // pass the input to another function to make the exploit more realistic.
    gets(master_key_input);
    
    process_key(master_key_input);

    // This line should never be reached if the exploit is successful.
    printf("\n[ACCESS DENIED] - Key signature mismatch. System integrity maintained.\n");

    return 0;
}
