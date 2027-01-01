package ptit.code.string.j03022;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = "";

        while(sc.hasNextLine()) {
            s += sc.nextLine();
        }

        String[] arr = s.trim().toLowerCase().split("[?.!]");
        for (String line : arr) {
            line = line.trim();
//            System.out.println(line);
            String[] words = line.trim().split("\\s+");
            StringBuilder sb = new StringBuilder();
            String tmp = Character.toUpperCase(words[0].charAt(0)) + words[0].substring(1);
            sb.append(tmp).append(" ");

            for (int i = 1; i < words.length; ++i) {
                sb.append(words[i]).append(" ");
            }

            System.out.println(sb.toString().trim());
        }
    }
}
