package ptit.code.vao_ra_file.j07033;

import java.io.*;
import java.util.*;

class SinhVien implements Comparable<SinhVien> {
    private String ma, ten, lop, email;

    public SinhVien(String ma, String ten, String lop, String email) {
        this.ma = ma;
        this.ten = normalize(ten);
        this.lop = lop;
        this.email = email;
    }

    private String normalize(String s) {
        String[] arr = s.trim().toLowerCase().split("\\s+");
        StringBuilder sb = new StringBuilder();

        for (String x : arr) {
            sb.append(Character.toUpperCase(x.charAt(0)))
                    .append(x.substring(1))
                    .append(" ");
        }

        return sb.toString().trim();
    }

    @Override
    public int compareTo(SinhVien o) {
        return this.ma.compareTo(o.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + lop + " " + email;
    }
}

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new FileReader("SINHVIEN.in"));

        int n = Integer.parseInt(br.readLine().trim());
        ArrayList<SinhVien> list = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            list.add(new SinhVien(
                    br.readLine().trim(),
                    br.readLine(),
                    br.readLine().trim(),
                    br.readLine().trim()
            ));
        }

        Collections.sort(list);

        for (SinhVien x : list) {
            System.out.println(x);
        }

        br.close();
    }
}
