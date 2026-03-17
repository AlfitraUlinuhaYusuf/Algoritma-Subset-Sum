import time

def solve_subset_sum(nums, target, index, current_subset):
    current_sum = sum(current_subset)
    indent = "  " * index 

    # 1. Tampilkan status saat ini
    print(f"{indent} -> Cek Angka: {nums[index] if index < len(nums) else 'Selesai'}")
    print(f"{indent}   Keranjang: {current_subset} (Total: {current_sum})")

    # BASE CASE: Jika target tercapai
    if current_sum == target:
        print(f"{indent}   BERHASIL! Kombinasi ditemukan.")
        return True, current_subset

    # BASE CASE: Jika gagal (melebihi target atau angka habis)
    if current_sum > target or index >= len(nums):
        status = "LEBIH" if current_sum > target else "HABIS"
        print(f"{indent}   SALAH! {status}! Mundur (Backtrack)...")
        return False, []

    # --- LANGKAH BACKTRACKING ---

    # PILIHAN 1: Masukkan angka ke dalam subset (Eksplorasi)
    angka_skrg = nums[index]
    print(f"{indent}   [+] Coba masukkan {angka_skrg}...")
    current_subset.append(angka_skrg)
    
    time.sleep(0.5) # Jeda untuk demo video
    
    ketemu, hasil = solve_subset_sum(nums, target, index + 1, current_subset)
    if ketemu:
        return True, hasil

    # PILIHAN 2: BACKTRACK (Keluarkan angka karena buntu)
    print(f"{indent}   [|<<] BACKTRACK: Keluarkan {angka_skrg}...")
    current_subset.pop() 

    # PILIHAN 3: Abaikan angka ini, lanjut ke angka berikutnya
    print(f"{indent}   [>>|] Coba lewati {angka_skrg}...")
    return solve_subset_sum(nums, target, index + 1, current_subset)

# Data Uji Sederhana
data_angka = [3, 4, 5, 2]
target_nilai = 9

print(f"Mencari subset dari {data_angka} yang jumlahnya {target_nilai}\n")
sukses, solusi = solve_subset_sum(data_angka, target_nilai, 0, [])

if sukses:
    print(f"\nSOLUSI AKHIR: {solusi} = {target_nilai}")
else:
    print("\nTidak ada solusi yang cocok.")