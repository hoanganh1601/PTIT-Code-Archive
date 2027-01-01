package ptit.code.vao_ra_file.j07084;

import java.io.File;
import java.io.FileNotFoundException;
import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

class SinhVien implements Comparable<SinhVien> {
    private String ten;
    private long thoiGian;

    private final SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy HH:mm:ss");

    public SinhVien(String ten, String batDau, String ketThuc) throws ParseException {
        this.ten = ten;
        this.thoiGian = (sdf.parse(ketThuc).getTime() - sdf.parse(batDau).getTime()) / (1000 * 60);
    }


    @Override
    public int compareTo(SinhVien other) {
        int check = Long.compare(other.thoiGian, this.thoiGian);
        if(check != 0) return check;

        return this.ten.compareTo(other.ten);
    }

    @Override
    public String toString() {
        return ten + " " + thoiGian;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException, ParseException {
        Scanner sc = new Scanner(new File("ONLINE.in"));
        int n = Integer.parseInt(sc.nextLine());
        ArrayList<SinhVien> arr = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            SinhVien sv = new SinhVien(sc.nextLine(), sc.nextLine(), sc.nextLine());
            arr.add(sv);
        }

        Collections.sort(arr);
        for (SinhVien sv : arr) {
            System.out.println(sv);
        }
    }
}
