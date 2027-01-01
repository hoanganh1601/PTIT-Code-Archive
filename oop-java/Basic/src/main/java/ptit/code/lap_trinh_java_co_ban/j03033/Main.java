package ptit.code.lap_trinh_java_co_ban.j03033;

import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            BigInteger a = sc.nextBigInteger();
            BigInteger b = sc.nextBigInteger();

            System.out.println(a.divide(a.gcd(b)).multiply(b));
        }
    }
}
