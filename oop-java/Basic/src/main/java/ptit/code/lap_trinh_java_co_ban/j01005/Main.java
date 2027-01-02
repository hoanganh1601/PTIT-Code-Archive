package ptit.code.lap_trinh_java_co_ban.j01005;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        byte test = sc.nextByte();
        while(test-- > 0) {
            int n = sc.nextInt(), height = sc.nextInt();

            for (int i = 1; i <= n - 1; ++i) {
                double res = Math.sqrt(1.0 * height * height * i / n);
                System.out.printf("%.6f ", res);
            }
            System.out.println();
        }
    }
}
