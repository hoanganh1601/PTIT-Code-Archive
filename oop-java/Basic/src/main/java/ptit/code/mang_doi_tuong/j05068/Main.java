package ptit.code.mang_doi_tuong.j05068;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

class DonHang implements Comparable<DonHang> {
    private String ma, hang;
    private long soLuong, donGia, thue, thanhTien;

    public DonHang(String ma, long soLuong) {
        this.ma = ma;
        this.soLuong = soLuong;
        this.donGia = getDonGia();
        this.hang = getHang();
        this.thue = getThue();
        this.thanhTien = getThanhTien();
    }

    private long getDonGia() {
        char loai = ma.charAt(0);
        switch(loai) {
            case 'X': return 128000;
            case 'D': return 11200;
            case 'N': return 9700;
            default: return 0;
        }
    }

    private String getHang() {
        String tmp = ma.substring(ma.length() - 2);

        switch(tmp) {
            case "BP": return "British Petro";
            case "ES": return "Esso";
            case "SH": return "Shell";
            case "CA": return "Castrol";
            case "MO": return "Mobil";
            default: return "Trong Nuoc";
        }
    }

    private long getThue() {
        if(ma.endsWith("TN")) return 0;
        char loai = ma.charAt(0);
        long tien = donGia * soLuong;

        switch(loai) {
            case 'X': return tien * 3 / 100;
            case 'D': return tien * 35 / 1000;
            case 'N': return tien * 2 / 100;
            default: return tien;
        }
    }

    private long getThanhTien() {
        return donGia * soLuong + getThue();
    }

    @Override
    public String toString() {
        return ma + " " + hang + " " + donGia + " " + thue + " " + thanhTien;
    }

    @Override
    public int compareTo(DonHang other) {
        return Long.compare(other.thanhTien, this.thanhTien);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine());
        ArrayList<DonHang> arr = new ArrayList<>();
        for (int i = 1; i <= n; ++i) {
            DonHang dh = new DonHang(sc.next(), sc.nextLong());
            arr.add(dh);
        }

        Collections.sort(arr);
        for (DonHang dh : arr) {
            System.out.println(dh);
        }
    }
}

