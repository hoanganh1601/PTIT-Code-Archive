package ptit.code.lap_trinh_java_co_ban.j01022;

import java.util.Scanner;

public class Main {

    private static long fibo[] = new long[93];

    private static void init() {
        fibo[0] = 0;
        fibo[1] = 1;

        for (int i = 2; i < 93; ++i) {
            fibo[i] = fibo[i - 1] + fibo[i - 2];
        }
    }

    private static char search(int n, long k) {
        if(n == 1) return '0';
        else if(n == 2) return '1';

        if(k <= fibo[n - 2]) return search(n - 2, k);
        else return search(n - 1, k - fibo[n - 2]);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        init();

        int test = sc.nextInt();

        while(test-- > 0) {
            int n = sc.nextInt();
            long k = sc.nextLong();
            System.out.println(search(n, k));
        }
    }
}
