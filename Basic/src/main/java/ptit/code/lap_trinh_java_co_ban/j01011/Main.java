package ptit.code.lap_trinh_java_co_ban.j01011;

import java.util.Scanner;

public class Main {
    private static long gcd(long a, long b) {
        if(b == 0) return a;
        return gcd(b, a % b);
    }

    private static long lcm(long a, long b) {
        return a / gcd(a, b) * b;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            long a = sc.nextLong(), b = sc.nextLong();
            System.out.println(lcm(a, b)+ " " + gcd(a, b));
        }
    }
}
