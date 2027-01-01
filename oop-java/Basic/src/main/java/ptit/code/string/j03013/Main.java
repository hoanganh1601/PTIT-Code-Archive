package ptit.code.string.j03013;

import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            String s1 = sc.next();
            String s2 = sc.next();
            int maxLength = Math.max(s1.length(), s2.length());

            BigInteger a = new BigInteger(s1);
            BigInteger b = new BigInteger(s2);
            BigInteger diff = a.subtract(b).abs();

            String res = diff.toString();
            StringBuilder sb = new StringBuilder();
            while(res.length() + sb.length() < maxLength) {
                sb.append(0);
            }
            sb.append(res);

            System.out.println(sb.toString());
        }

        sc.close();
    }
}
