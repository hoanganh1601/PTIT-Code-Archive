package ptit.code.string.j03032;

import java.io.*;
import java.util.Scanner;
import java.util.StringTokenizer;

public class Main {
    public static void main(String[] args) throws IOException {
        Scanner sc = new Scanner(System.in);

        int test = Integer.parseInt(sc.nextLine());

        while (test-- > 0) {
            StringTokenizer st = new StringTokenizer(sc.nextLine());
            StringBuilder res = new StringBuilder();

            while (st.hasMoreTokens()) {
                StringBuilder word = new StringBuilder(st.nextToken());
                res.append(word.reverse()).append(" ");
            }

            System.out.println(res.toString().trim());
        }
    }
}
