package ptit.code.mang_doi_tuong.j05080;

import java.util.*;

class Lop implements Comparable<Lop> {
    private String ma, tenLop, nhomLop, tenGV;

    public Lop(String ma, String tenLop, String nhomLop, String tenGV) {
        this.ma = ma;
        this.tenLop = tenLop;
        this.nhomLop = nhomLop;
        this.tenGV = tenGV;
    }

    public String getTenGV() {
        return tenGV;
    }

    public String getMa() {
        return ma;
    }

    @Override
    public String toString() {
        return ma + " " + tenLop + " " + nhomLop;
    }

    @Override
    public int compareTo(Lop other) {
        int check = this.ma.compareTo(other.ma);
        if(check != 0) return check;

        return this.nhomLop.compareTo(other.nhomLop);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        HashMap<String, ArrayList<Lop>> map = new HashMap<>();

        int n = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine();
            String ten = sc.nextLine();
            String nhom = sc.nextLine();
            String tenGV = sc.nextLine();

            Lop lop = new Lop(ma, ten, nhom, tenGV);

            // Nhóm theo tên giảng viên
            if (!map.containsKey(tenGV)) {
                map.put(tenGV, new ArrayList<>());
            }
            map.get(tenGV).add(lop);
        }

        // Sap xep tung ArrrayList cua cach ma
        for (ArrayList<Lop> arr : map.values()) {
            Collections.sort(arr);
        }

        int q = Integer.parseInt(sc.nextLine());
        while(q-- > 0) {
            String ten = sc.nextLine();

            System.out.printf("Danh sach cho giang vien %s:\n", ten);
            if(map.containsKey(ten)) {
                for (Lop lop : map.get(ten)) {
                    System.out.println(lop);
                }
            }
        }
    }
}

