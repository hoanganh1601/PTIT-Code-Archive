package ptit.code.string.j03016;

import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            BigInteger num = sc.nextBigInteger();
            if(num.mod(BigInteger.valueOf(11)).equals(BigInteger.ZERO)) System.out.println(1);
            else System.out.println(0);
        }

        sc.close();
    }
}