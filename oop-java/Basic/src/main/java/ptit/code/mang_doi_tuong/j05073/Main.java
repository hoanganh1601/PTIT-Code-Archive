package ptit.code.mang_doi_tuong.j05073;

import java.util.Scanner;

class DonHang {
    private String ma;
    private long donGia, soLuong;
    private double thue, giaBan, phiVanChuyen;

    public DonHang(String ma, long donGia, long soLuong) {
        this.ma = ma;
        this.donGia = donGia;
        this.soLuong = soLuong;

        this.thue = getThue();
        this.phiVanChuyen = getPhiVanChuyen();
        this.giaBan = getGiaBan();
    }

    private double getThue() {
        char x = ma.charAt(0);

        double res = 0;
        switch(x) {
            case 'T': {res = 29; break;}
            case 'C': {res = 10; break;}
            case 'D': {res = 8; break;}
            default: res = 2;
        }

        if(ma.endsWith("C")) res *= 0.95;

        return res;
    }

    private double getPhiVanChuyen() {
        char x = ma.charAt(0);
        switch(x) {
            case 'T': return 4;
            case 'C': return 3;
            case 'D': return 2.5;
            default: return 0.5;
        }
    }

    private double getGiaBan() {
        double tienHang = 1.0 * donGia * soLuong;
        double tienThue = tienHang * thue / 100.0;
        double tienPhiVanChuyen = tienHang * phiVanChuyen / 100.0;

        double tongChiPhi = tienHang + tienThue + tienPhiVanChuyen;
        double loiNhuan = tongChiPhi * 0.2;

        double res = (tongChiPhi + loiNhuan) / soLuong;

        return Math.round(res * 100.0) / 100.0;
    }

    @Override
    public String toString() {
        return ma + " " + String.format("%.2f", giaBan);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= n; ++i) {
            String ma = sc.next();
            long donGia = sc.nextLong(), soLuong = sc.nextLong();

            DonHang dh = new DonHang(ma, donGia, soLuong);
            System.out.println(dh);
        }
    }
}
