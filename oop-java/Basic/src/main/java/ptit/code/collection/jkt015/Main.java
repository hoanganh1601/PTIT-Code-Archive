package ptit.code.collection.jkt015;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(
                new InputStreamReader(System.in));

        String s = br.readLine();

        StringBuilder left = new StringBuilder();
        StringBuilder right = new StringBuilder();

        for (char x : s.toCharArray()) {
            if (x == '<') {
                if (left.length() > 0) {
                    right.append(left.charAt(left.length() - 1));
                    left.deleteCharAt(left.length() - 1);
                }
            }
            else if (x == '>') {
                if (right.length() > 0) {
                    left.append(right.charAt(right.length() - 1));
                    right.deleteCharAt(right.length() - 1);
                }
            }
            else if (x == '-') {
                if (left.length() > 0) {
                    left.deleteCharAt(left.length() - 1);
                }
            }
            else {
                left.append(x);
            }
        }

        System.out.println(left.append(right.reverse()));
    }
}
