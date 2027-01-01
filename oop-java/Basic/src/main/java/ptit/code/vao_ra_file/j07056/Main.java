package ptit.code.vao_ra_file.j07056;

import java.io.*;
import java.util.*;

class KhachHang implements Comparable<KhachHang> {
    private String ma, ten;
    private long trongMuc, vuotMuc, vat, tong;

    public KhachHang(int id, String ten, String loai, long dau, long cuoi) {
        this.ma = String.format("KH%02d", id);
        this.ten = chuanHoa(ten);

        long soDien = cuoi - dau;
        int dm = dinhMuc(loai);

        this.trongMuc = Math.min(soDien, dm) * 450;
        this.vuotMuc = Math.max(0, soDien - dm) * 1000;
        this.vat = vuotMuc * 5 / 100;
        this.tong = trongMuc + vuotMuc + vat;
    }

    private int dinhMuc(String loai) {
        switch (loai) {
            case "A": return 100;
            case "B": return 500;
            default: return 200;
        }
    }

    private String chuanHoa(String ten) {
        String[] a = ten.trim().toLowerCase().split("\\s+");

        for (int i = 0; i < a.length; ++i) {
            a[i] = Character.toUpperCase(a[i].charAt(0)) + a[i].substring(1);
        }

        return String.join(" ", a);
    }

    @Override
    public int compareTo(KhachHang other) {
        return Long.compare(other.tong, this.tong);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + trongMuc + " " + vuotMuc + " " + vat + " " + tong;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("KHACHHANG.in"));

        int n = Integer.parseInt(sc.nextLine().trim());
        ArrayList<KhachHang> ds = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            String ten = sc.nextLine();

            String[] a = sc.nextLine().trim().split("\\s+");

            String loai = a[0];
            long dau = Long.parseLong(a[1]);
            long cuoi = Long.parseLong(a[2]);

            ds.add(new KhachHang(i, ten, loai, dau, cuoi));
        }

        sc.close();

        Collections.sort(ds);

        for (KhachHang kh : ds) {
            System.out.println(kh);
        }
    }
}
