package ptit.code.vao_ra_file.j07071;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

class GiangVien implements Comparable<GiangVien> {
    private String hoTen, ho, ten, vietTat;

    public GiangVien(String hoTen) {
        this.hoTen = hoTen;
        String[] arr = hoTen.trim().split("\\s+");

        this.ho = arr[0];
        this.ten = arr[arr.length - 1];

        StringBuilder sb = new StringBuilder();
        for (String x : arr) {
            if(sb.length() > 0) sb.append(".");
            sb.append(x.charAt(0));
        }
        this.vietTat = sb.toString();
    }

    public boolean isValid(String s) {
        if(s.length() != vietTat.length()) return false;
        for (int i = 0; i < s.length(); ++i) {
            if(s.charAt(i) != '*' && s.charAt(i) != vietTat.charAt(i)) return false;
        }
        return true;
    }

    @Override
    public int compareTo(GiangVien other) {
        int check = this.ten.compareTo(other.ten);
        if(check != 0) return check;

        return this.ho.compareTo(other.ho);
    }

    @Override
    public String toString() {
        return hoTen;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("DANHSACH.in"));
        int n = Integer.parseInt(sc.nextLine());

        ArrayList<GiangVien> list = new ArrayList<>();
        for (int i = 1; i <= n; ++i) {
            list.add(new GiangVien(sc.nextLine()));
        }
        Collections.sort(list);

        int q = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= q; ++i) {
            String check = sc.nextLine().trim();

            for (GiangVien gv : list) {
                if(gv.isValid(check)) {
                    System.out.println(gv);
                }
            }
        }
    }
}
