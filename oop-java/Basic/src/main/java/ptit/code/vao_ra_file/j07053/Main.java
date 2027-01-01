package ptit.code.vao_ra_file.j07053;

import java.io.*;
import java.util.*;

class ThiSinh {
    private String ma, ten;
    private int tuoi, diem;

    public ThiSinh(int id, String ten, String ngaySinh,
                   double lt, double th) {
        this.ma = String.format("PH%02d", id);
        this.ten = chuanHoa(ten);
        this.tuoi = 2021 - Integer.parseInt(ngaySinh.split("/")[2]);

        double tong = (lt + th) / 2 + diemThuong(lt, th);
        this.diem = Math.min(10, (int) Math.round(tong));
    }

    private String chuanHoa(String ten) {
        String[] a = ten.trim().toLowerCase().split("\\s+");

        for (int i = 0; i < a.length; i++) {
            a[i] = Character.toUpperCase(a[i].charAt(0)) + a[i].substring(1);
        }

        return String.join(" ", a);
    }

    private double diemThuong(double lt, double th) {
        double min = Math.min(lt, th);

        if (min >= 8) return 1;
        if (min >= 7.5) return 0.5;
        return 0;
    }

    private String xepLoai() {
        if (diem < 5) return "Truot";
        if (diem <= 6) return "Trung binh";
        if (diem == 7) return "Kha";
        if (diem == 8) return "Gioi";
        return "Xuat sac";
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + tuoi + " " + diem + " " + xepLoai();
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("XETTUYEN.in"));

        int n = Integer.parseInt(sc.nextLine().trim());

        for (int i = 1; i <= n; ++i) {
            String ten = sc.nextLine();
            String ngaySinh = sc.nextLine().trim();
            double lt = Double.parseDouble(sc.nextLine());
            double th = Double.parseDouble(sc.nextLine());

            System.out.println(new ThiSinh(i, ten, ngaySinh, lt, th));
        }

        sc.close();
    }
}