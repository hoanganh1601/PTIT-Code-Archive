package ptit.code.vao_ra_file.j07037;

import java.io.*;
import java.util.*;

class DoanhNghiep implements Comparable<DoanhNghiep> {
    private String ma, ten;
    private int soLuong;

    public DoanhNghiep(String ma, String ten, int soLuong) {
        this.ma = ma;
        this.ten = ten;
        this.soLuong = soLuong;
    }

    @Override
    public int compareTo(DoanhNghiep other) {
        return this.ma.compareTo(other.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + soLuong;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("DN.in"));

        int n = Integer.parseInt(sc.nextLine().trim());

        ArrayList<DoanhNghiep> arr = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            String ma = sc.nextLine().trim();
            String ten = sc.nextLine().trim();
            int soLuong = Integer.parseInt(sc.nextLine().trim());

            arr.add(new DoanhNghiep(ma, ten, soLuong));
        }

        Collections.sort(arr);

        for (DoanhNghiep x : arr) {
            System.out.println(x);
        }

        sc.close();
    }
}