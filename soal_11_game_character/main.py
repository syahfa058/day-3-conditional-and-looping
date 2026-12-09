# Soal 1 - Game Character (class, object, __init__, self, method, inheritance)
# Baca instruksi lengkap di README.md pada folder ini.


class Character:
    """Karakter dasar dalam sebuah game."""

    def __init__(self, name, max_hp):
        """
        Simpan name dan max_hp.
        Buat juga atribut hp yang nilai awalnya penuh (sama dengan max_hp).
        """
        # TODO
        pass

    def take_damage(self, amount):
        """Kurangi hp. hp tidak boleh di bawah 0. amount <= 0 diabaikan."""
        # TODO
        pass

    def heal(self, amount):
        """
        Tambah hp. hp tidak boleh melebihi max_hp. amount <= 0 diabaikan.
        Karakter yang sudah mati (hp == 0) tidak bisa disembuhkan.
        """
        # TODO
        pass

    def is_alive(self):
        """Kembalikan True jika hp lebih dari 0, selain itu False."""
        # TODO
        pass

    def get_info(self):
        """Kembalikan string dengan format 'Arthur | HP: 80/100'."""
        # TODO
        pass


# TODO: buat class Mage yang MEWARISI Character.
#
# Mage punya atribut tambahan max_mana dan mana (nilai awal mana penuh),
# serta method cast_spell(target, cost, damage), restore_mana(amount),
# dan get_mana_info().
# Baca detailnya di README.md.


if __name__ == "__main__":
    # TODO: buat minimal dua Character dan satu Mage, panggil method-nya,
    #       lalu print hasilnya untuk memastikan semuanya berjalan.
    pass


class Character:
    def __init__(self, name, max_hp):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp

    def take_damage(self, amount):
        if amount <= 0:
            return
        self.hp -= amount

        if self.hp < 0:
            self.hp = 0

    def heal(self, amount):
        if amount <= 0 or self.hp == 0:
            return

        self.hp += amount

        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def is_alive(self):
        return self.hp > 0

    def get_info(self):
        return f"{self.name} | HP: {self.hp}/{self.max_hp}"

class Mage(Character):
    def __init__(self, name, max_hp, max_mana):
        super().__init__(name, max_hp)
        self.max_mana = max_mana
        self.mana = max_mana

    def cast_spell(self, target, cost, damage):
        if self.hp == 0 or self.mana < cost:
            return False

        if cost <= 0 or damage <= 0:
            return False

        self.mana -= cost
        target.take_damage(damage)

        return True

    def restore_mana(self, amount):
        if amount <= 0:
            return

        self.mana += amount

        if self.mana > self.max_mana:
            self.mana = self.max_mana

    def get_mana_info(self):
        return f"{self.name} | MANA: {self.mana}/{self.max_mana}"

kirby = Character("Kirby", 100)
mario = Character("Mario", 40)
goblin = Character("Goblin", 100)

balmond_ganteng = Mage("Balmond_Ganteng", 80, 50)

kirby.take_damage(30)
kirby.heal(10)

print(kirby.get_info())
print("Kirby alive:", kirby.is_alive())

berhasil = balmond_ganteng.cast_spell(goblin, 20, 15)

print("Spell berhasil:", berhasil)
print(balmond_ganteng.get_info())
print(balmond_ganteng.get_mana_info())
print(goblin.get_info())

balmond_ganteng.restore_mana(100)

print(balmond_ganteng.get_mana_info())

mario.take_damage(500)
mario.heal(20)

print(mario.get_info())
print("Mario alive:", mario.is_alive())
