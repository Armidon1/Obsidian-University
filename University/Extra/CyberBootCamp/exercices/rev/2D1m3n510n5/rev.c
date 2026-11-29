#include <math.h>

int main(void) {
    double A[10][14];               // [ M | C ]
    for (int k = 0; k < 10; k++) {
        for (int n = 0; n < 10; n++) A[k][n]      = matrix[10*k + n];
        for (int m = 0; m < 4;  m++) A[k][10 + m] = checkycheck[4*k + m];
    }

    for (int c = 0; c < 10; c++) {
        int p = c;                                   // pivot parziale
        for (int r = c + 1; r < 10; r++)
            if (fabs(A[r][c]) > fabs(A[p][c])) p = r;
        for (int j = 0; j < 14; j++) { double t = A[c][j]; A[c][j] = A[p][j]; A[p][j] = t; }

        double piv = A[c][c];
        for (int j = 0; j < 14; j++) A[c][j] /= piv;
        for (int r = 0; r < 10; r++) {
            if (r == c) continue;
            double f = A[r][c];
            for (int j = 0; j < 14; j++) A[r][j] -= f * A[c][j];
        }
    }

    char userinput[41];
    for (int n = 0; n < 10; n++)
        for (int m = 0; m < 4; m++)
            userinput[4*n + m] = (char) lround(A[n][10 + m]);
    userinput[40] = 0;
    printf("%s\n", userinput);
    return 0;
}