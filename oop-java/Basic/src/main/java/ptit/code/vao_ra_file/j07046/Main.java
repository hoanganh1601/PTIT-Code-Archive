package ptit.code.vao_ra_file.j07046;

import java.io.*;
import java.util.*;
import java.text.*;

class KhachHang implements Comparable<KhachHang> {
    private String ma, ten, maPhong;
    private long soNgay;

    public KhachHang(int id, String ten, String maPhong,
                     String ngayDen, String ngayDi) throws ParseException {
        this.ma = String.format("KH%02d", id);
        this.ten = ten;
        this.maPhong = maPhong;

        SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy");
        sdf.setTimeZone(TimeZone.getTimeZone("UTC"));

        Date start = sdf.parse(ngayDen);
        Date end = sdf.parse(ngayDi);

        this.soNgay = (end.getTime() - start.getTime()) / (1000L * 60 * 60 * 24);
    }

    @Override
    public int compareTo(KhachHang o) {
        return Long.compare(o.soNgay, this.soNgay);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + maPhong + " " + soNgay;
    }
}

public class Main {
    public static void main(String[] args) throws IOException, ParseException {
        Scanner sc = new Scanner(new File("KHACH.in"));

        int n = Integer.parseInt(sc.nextLine().trim());

        ArrayList<KhachHang> arr = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            arr.add(new KhachHang(
                    i,
                    sc.nextLine().trim(),
                    sc.nextLine().trim(),
                    sc.nextLine().trim(),
                    sc.nextLine().trim()
            ));
        }

        Collections.sort(arr);

        for (KhachHang x : arr) {
            System.out.println(x);
        }

        sc.close();
    }
}
