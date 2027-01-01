package ptit.code.lap_trinh_java_co_ban.j01009;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int num = sc.nextInt();

        long res = 0;
        long factorial = 1;

        for (long i = 1; i <= num; ++i) {
            factorial *= i;
            res += factorial;
        }
        System.out.print(res);
    }
}
