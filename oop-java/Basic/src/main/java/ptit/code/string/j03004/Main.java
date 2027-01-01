package ptit.code.string.j03004;

import java.util.Scanner;

public class Main {
    public static String normalize(String name) {
        StringBuilder res = new StringBuilder();
        res.append(Character.toUpperCase(name.charAt(0)));

        String tmp = name.toLowerCase();
        for (int i = 1; i < name.length(); ++i) {
            res.append(tmp.charAt(i));
        }

        return res.toString().trim();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();
        while(test-- > 0) {
            String name = sc.nextLine();
            String[] arr = name.trim().split("\\s+");

            StringBuilder sb = new StringBuilder();
            for (String priName : arr) {
                sb.append(normalize(priName)).append(" ");
            }

            System.out.println(sb.toString().trim());
        }

        sc.close();
    }
}
