package ptit.code.string.j03005;

import java.util.Scanner;

public class Main {
    public static String normalize(String name) {
        String first = String.valueOf(name.charAt(0)).toUpperCase();
        String last = name.substring(1).toLowerCase();

        return first + last;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();
        while(test-- > 0) {
            String name = sc.nextLine();
            String[] arr = name.trim().split("\\s+");

            StringBuilder sb = new StringBuilder();

            for (int i = 1; i < arr.length; ++i) {
                if(i != arr.length - 1) {
                    sb.append(normalize(arr[i])).append(" ");
                }
                else{
                    sb.append(normalize(arr[i])).append(", ");
                }
            }

            sb.append(arr[0].toUpperCase());
            System.out.println(sb.toString().trim());
        }

        sc.close();
    }
}
