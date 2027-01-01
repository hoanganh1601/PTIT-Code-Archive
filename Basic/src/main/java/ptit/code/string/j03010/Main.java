package ptit.code.string.j03010;

import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Main {
    public static String convert(String name) {
        String[] arr = name.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();
        sb.append(arr[arr.length - 1].toLowerCase());

        for (int i = 0; i < arr.length - 1; ++i) {
            sb.append(String.valueOf(arr[i].charAt(0)).toLowerCase());
        }

        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();

        Map<String, Integer> mp = new HashMap<>();
        while(test-- > 0) {
            String name = sc.nextLine();
            String first = convert(name);

            if(mp.containsKey(first)) {
                mp.put(first, mp.get(first) + 1);
            }
            else {
                mp.put(first, 1);
            }

            int cnt = mp.get(first);
            if(cnt == 1) {
                System.out.println(first + "@ptit.edu.vn");
            }
            else {
                System.out.println(first + cnt + "@ptit.edu.vn");
            }
        }
//
//        for(Map.Entry<String, Integer> entry : mp.entrySet()) {
//            System.out.println(entry.getKey() + " " + entry.getValue());
//        }

        sc.close();
    }
}
