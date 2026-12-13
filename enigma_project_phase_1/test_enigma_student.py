import unittest
from enigma_starter_simplified import make_machine, Plugboard, Rotor, ROTOR_SPECS

class TestStudentEnigma(unittest.TestCase):
    def test_reference_aaaaa(self): self.assertEqual(make_machine().process_text('AAAAA'), 'BDZGO')
    def test_reference_helloworld(self): self.assertEqual(make_machine().process_text('HELLOWORLD'), 'ILBDAAMTAZ')
    def test_nonletters_do_not_step(self):
        m=make_machine(); self.assertEqual(m.process_text('!? 123'), ''); self.assertEqual(m.positions,'AAA')
    def test_round_trip_fresh_machine(self):
        settings=dict(positions='MCK',pairs=('AB','CD','EF')); c=make_machine(**settings).process_text('ATTACK AT DAWN')
        self.assertEqual(make_machine(**settings).process_text(c),'ATTACKATDAWN')
    def test_invalid_plugboard_rejected(self):
        with self.assertRaises(ValueError): Plugboard(('AB','BC'))
    def test_invalid_rotor_position_rejected(self):
        with self.assertRaises(ValueError): Rotor('I',ROTOR_SPECS['I'][0],'Q','?')
    def test_forward_backward_inverse(self):
        r=Rotor('I',ROTOR_SPECS['I'][0],'Q','M')
        for x in range(26): self.assertEqual(r.backward(r.forward(x)),x)
    def test_double_step(self):
        m=make_machine('ADU'); self.assertEqual([m._step_rotors() or m.positions for _ in range(3)],['ADV','AEW','BFX'])

if __name__=='__main__': unittest.main()
