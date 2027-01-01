package ptit.classroom.thuc_hanh_03.bai_11;

import java.util.*;

class TuyenXe implements Comparable<TuyenXe> {
    private String ma, hoTen, ngayDi, kieuNgay;
    private int soHieu, soLuot;
    private long doanhThu;

    public TuyenXe(int stt, String hoTen, String ngayDi, int soHieu, int soLuot, String kieuNgay) {
        this.hoTen = hoTen;
        this.ngayDi = ngayDi;
        this.soHieu = soHieu;
        this.soLuot = soLuot;
        this.kieuNgay = kieuNgay;
        this.ma = "HN" + soHieu + String.format("%02d", stt);

        double donGia = (soLuot < 5) ? 800.0 : (soLuot <= 10 ? 780.0 : 750.0);
        double tong = soLuot * donGia;
        String kn = kieuNgay.trim().toLowerCase();
        if (kn.equals("nghi")) tong *= 1.1;
        else if (kn.equals("le")) tong *= 1.2;
        this.doanhThu = Math.round(tong);
    }

    @Override
    public int compareTo(TuyenXe other) {
        if (this.doanhThu != other.doanhThu) {
            return Long.compare(other.doanhThu, this.doanhThu);
        }
        return Integer.compare(other.soHieu, this.soHieu);
    }

    @Override
    public String toString() {
        return ma + " " + hoTen + " " + ngayDi + " " + soHieu + " " + soLuot + " " + kieuNgay + " " + doanhThu;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLine()) return;

        int n = Integer.parseInt(sc.nextLine().trim());
        List<TuyenXe> list = new ArrayList<>();

        for (int i = 1; i <= n; i++) {
            String hoTen = sc.nextLine().trim();
            String ngayDi = sc.nextLine().trim();
            int soHieu = Integer.parseInt(sc.nextLine().trim());
            int soLuot = Integer.parseInt(sc.nextLine().trim());
            String kieuNgay = sc.nextLine().trim();
            list.add(new TuyenXe(i, hoTen, ngayDi, soHieu, soLuot, kieuNgay));
        }

        Collections.sort(list);
        for (TuyenXe tx : list) {
            System.out.println(tx);
        }
        sc.close();
    }
}
