package ptit.code.vao_ra_file.j07077;

import java.io.*;
import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    static String s;
    static int pos;

    // Đọc số hoặc xử lý dấu ngoặc
    static BigInteger factor() {
        if (s.charAt(pos) == '(') {
            pos++;
            BigInteger value = expression();
            pos++;
            return value;
        }

        int start = pos;
        while (pos < s.length() && Character.isDigit(s.charAt(pos))) {
            pos++;
        }

        return new BigInteger(s.substring(start, pos));
    }

    // Xử lý nhân chia
    static BigInteger term() {
        BigInteger res = factor();

        while (pos < s.length()) {
            char op = s.charAt(pos);

            if (op != '*' && op != '/') break;

            pos++;
            BigInteger b = factor();

            if (op == '*') res = res.multiply(b);
            else res = res.divide(b);
        }

        return res;
    }

    // Xử lý cộng trừ
    static BigInteger expression() {
        BigInteger res = term();

        while (pos < s.length()) {
            char op = s.charAt(pos);

            if (op != '+' && op != '-') break;

            pos++;
            BigInteger b = term();

            if (op == '+') res = res.add(b);
            else res = res.subtract(b);
        }

        return res;
    }

    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("BIEUTHUC.in"));

        int test = Integer.parseInt(sc.nextLine().trim());

        while (test-- > 0) {
            s = sc.nextLine().replaceAll("\\s+", "");
            pos = 0;

            System.out.println(expression());
        }

        sc.close();
    }
}

