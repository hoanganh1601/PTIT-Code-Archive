package ptit.code.mang_doi_tuong.j05076;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.Scanner;

class Hang {
    private String ma, ten, xepLoai;

    public Hang(String ma, String ten, String xepLoai) {
        this.ma = ma;
        this.ten = ten;
        this.xepLoai = xepLoai;
    }

    public String getMa() {
        return ma;
    }

    public long getLoiNhuan() {
        switch(xepLoai){
            case "A": return 8;
            case "B": return 5;
            default: return 2;
        }
    }

    @Override
    public String toString() {
        return ma + " " + ten;
    }
}

class GiaoDich {
    private Hang hang;
    private long soNhap, donGiaNhap, soXuat;
    private long tongNhap, tongXuat;

    public GiaoDich(Hang hang, long soNhap, long donGiaNhap, long soXuat) {
        this.hang = hang;
        this.soNhap = soNhap;
        this.donGiaNhap = donGiaNhap;
        this.soXuat = soXuat;

        this.tongNhap = calTongNhap();
        this.tongXuat = calTongXuat();
    }

    private long calTongNhap() {
        return donGiaNhap * soNhap;
    }

    private long calTongXuat() {
        return soXuat * donGiaNhap * (hang.getLoiNhuan() + 100) / 100;
    }

    @Override
    public String toString() {
        return hang + " " + tongNhap + " " + tongXuat;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine());
        HashMap<String, Hang> map = new HashMap<>();
        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine(), ten = sc.nextLine(), loai = sc.nextLine();
            map.put(ma, new Hang(ma, ten ,loai));
        }

        int m = Integer.parseInt(sc.nextLine());
        ArrayList<GiaoDich> arr = new ArrayList<>();
        for (int i = 1; i <= m; ++i) {
            String ma = sc.next();
            long soNhap = sc.nextLong(), donGia = sc.nextLong(), soXuat = sc.nextLong();

            Hang hang = map.get(ma);
            arr.add(new GiaoDich(hang, soNhap, donGia, soXuat));
        }

        for(GiaoDich gd : arr) {
            System.out.println(gd);
        }
    }
}
