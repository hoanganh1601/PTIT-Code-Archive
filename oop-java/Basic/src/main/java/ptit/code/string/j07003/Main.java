package ptit.code.string.j07003;

import java.io.*;
import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("DATA.in"));

        String s = sc.next();

        while (s.length() > 1) {
            int mid = s.length() / 2;

            BigInteger a = new BigInteger(s.substring(0, mid));
            BigInteger b = new BigInteger(s.substring(mid));

            s = a.add(b).toString();

            System.out.println(s);
        }
    }
}
