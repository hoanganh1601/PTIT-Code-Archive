package ptit.code.string.j03039;

import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            BigInteger a = sc.nextBigInteger();
            BigInteger b = sc.nextBigInteger();

            if((a.mod(b).equals(BigInteger.ZERO)) || (b.mod(a).equals(BigInteger.ZERO))) {
                System.out.println("YES");
            }
            else System.out.println("NO");
        }
    }
}
