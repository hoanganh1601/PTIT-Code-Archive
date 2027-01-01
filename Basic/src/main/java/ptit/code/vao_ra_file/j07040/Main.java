package ptit.code.vao_ra_file.j07040;

import java.io.*;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("NHIPHAN.in")));
        ArrayList<String> arr = (ArrayList<String>) ois.readObject();
        ois.close();

        HashSet<String> se = new HashSet<>();
        for (String x : arr) {
            String[] list = x.trim().toLowerCase().split("\\s+");
            for (String tmp : list) {
                se.add(tmp);
            }
        }

        Scanner sc = new Scanner(new File("VANBAN.in"));

        while(sc.hasNext()) {
            String word = sc.next().toLowerCase();
            if(se.contains(word)) {
                System.out.println(word);
                se.remove(word);
            }
        }
        sc.close();
    }
}
