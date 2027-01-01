package ptit.code.lap_trinh_java_co_ban.j01014;

import java.util.Scanner;

public class Main {

    private static long maxDiv(long num) {
        long res = 2;

        for (long i = 2; i * i <= num; ++i) {
            if(num % i == 0) {
                res = i;
                while(num % i == 0) {
                    num /= i;
                }
            }
        }

        if(num > 1) {
            res = num;
        }
        return res;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            long num = sc.nextLong();
            System.out.println(maxDiv(num));
        }

        sc.close();
    }
}