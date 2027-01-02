package ptit.code.vao_ra_file.j07076;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.Arrays;
import java.util.Scanner;

class Matrix {
    private int n, m;
    private int[][] a;

    public Matrix(int n, int m) {
        this.n = n;
        this.m = m;
        this.a = new int[m][n];
    }

    public void input(Scanner sc) {
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < m; ++j) {
                this.a[j][i] = sc.nextInt();
            }
        }
    }

    public void sortColumn(int col) {
        Arrays.sort(this.a[col]);
    }

    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < m; ++j) {
                sb.append(a[j][i]).append(" ");
            }
            sb.append("\n");
        }

        return sb.toString().trim();
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("MATRIX.in"));
        int t = Integer.parseInt(sc.nextLine());
        while(t-- > 0) {
            int n = sc.nextInt(), m = sc.nextInt(), col = sc.nextInt();
            Matrix matrix = new Matrix(n, m);
            matrix.input(sc);
            matrix.sortColumn(col - 1);

            System.out.println(matrix);
        }
        sc.close();
    }
}
