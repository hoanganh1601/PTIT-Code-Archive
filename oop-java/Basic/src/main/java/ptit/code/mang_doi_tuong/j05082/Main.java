package ptit.code.mang_doi_tuong.j05082;

import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Date;
import java.util.Scanner;

class KhachHang implements Comparable<KhachHang> {
    private String ma, ten, gioiTinh, diaChi;
    private Date dob;

    private final SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy");

    public KhachHang(int ma, String ten, String gioiTinh, String dob, String diaChi) throws ParseException {
        this.ma = String.format("KH%03d", ma);
        this.ten = normalize(ten);
        this.gioiTinh = gioiTinh;
        this.dob = sdf.parse(dob);
        this.diaChi = diaChi;
    }

    private String normalize(String ten) {
        String[] arr = ten.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();
        for (String tmp : arr) {
            String nor = Character.toUpperCase(tmp.charAt(0)) + tmp.substring(1).toLowerCase();
            sb.append(nor).append(" ");
        }
        return sb.toString().trim();
    }

    @Override
    public int compareTo(KhachHang other) {
        int check = this.dob.compareTo(other.dob);
        return check;
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + gioiTinh + " " + diaChi + " " + sdf.format(dob);
    }
}

public class Main {
    public static void main(String[] args) throws ParseException {
        Scanner sc = new Scanner(System.in);
        ArrayList<KhachHang> arr = new ArrayList<>();
        int n = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= n; ++i) {
            arr.add(new KhachHang(i, sc.nextLine(), sc.nextLine(), sc.nextLine(), sc.nextLine()));
        }

        Collections.sort(arr);
        for (KhachHang kh : arr) {
            System.out.println(kh);
        }
    }
}
