package ptit.code.lap_trinh_java_co_ban.j01021;

import java.util.Scanner;

public class Main {
    private static int MOD = (int)1e9 + 7;

    private static long power(long a, long b) {
        if(a == 1 || b == 0) return 1;
        long tmp = power(a, b / 2) % MOD;
        tmp = (tmp % MOD) * (tmp % MOD) % MOD;

        if(b % 2 == 0) return tmp;
        else return (a % MOD) * (tmp % MOD) % MOD;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        while(sc.hasNextLong()) {
            long a = sc.nextLong(), b = sc.nextLong();
            if(a == 0 && b == 0) break;

            System.out.println(power(a, b));
        }
    }
}
