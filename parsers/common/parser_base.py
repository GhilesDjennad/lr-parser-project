"""
Classe de base pour tous les parseurs LR (LR(0), SLR, CLR, LALR).

Cette classe encapsule la logique commune de parsing :
- gestion de la pile d'états
- traitement des actions SHIFT, REDUCE, ACCEPT
- gestion des erreurs
- logging des étapes
"""


class LRParser:
    """
    Parser LR générique utilisant une table ACTION/GOTO.
    
    Tous les parseurs (LR(0), SLR, CLR, LALR) héritent de cette classe
    et ne changent que la construction de la table (ou de l'automate).
    """
    
    def __init__(self, word, table_result, start_state=0, empty="ε", debug=True):
        """
        Initialise le parser.
        
        Args:
            word: liste de tokens
            table_result: dict contenant "ACTION", "GOTO", "rules"
            start_state: état initial (généralement 0)
            empty: symbole epsilon
            debug: afficher les étapes
        """
        self.word = word
        self.table_result = table_result
        self.start_state = start_state
        self.empty = empty
        self.debug = debug
        
        # Extraire les tables et règles
        self.action_table = table_result["ACTION"]
        self.goto_table = table_result["GOTO"]
        self.rules = table_result["rules"]
        
        # Input = word + "$"
        self.inp = list(word) + ["$"]
        self.i = 0
        
        # Pile d'états
        self.stack = [start_state]
        
        # Trace des étapes
        self.steps = []
    
    def log(self, msg):
        """Log un message (affichage + historique)."""
        if self.debug:
            print(msg)
        self.steps.append(msg)
    
    def parse(self):
        """
        Lance l'algorithme de parsing.
        
        Returns:
            dict avec "accepted" (bool) et "steps" (list)
        """
        self.log(f"===== PARSING =====")
        self.log(f"Input = {self.inp}")
        
        while True:
            s = self.stack[-1]      # état courant
            a = self.inp[self.i]    # symbole courant
            
            # Vérifier si le symbole existe dans la table
            if a not in self.action_table[s]:
                self.log(f"[ERREUR] Symbole '{a}' non présent dans ACTION[{s}]")
                return {"accepted": False, "steps": self.steps}
            
            act = self.action_table[s][a]
            
            self.log(f"\nPile états = {self.stack} | reste = {self.inp[self.i:]} | ACTION[{s}][{a}] = {act}")
            
            # Traiter l'action
            if act == "":
                return self._handle_error(f"Aucune action définie pour (state={s}, symbol={a})")
            elif act == "acc":
                return self._handle_accept()
            elif act.startswith("s"):
                self._handle_shift(act)
            elif act.startswith("r"):
                self._handle_reduce(act)
            else:
                return self._handle_error(f"Action inconnue : {act}")
    
    def _handle_error(self, msg):
        """Traite une erreur de parsing."""
        self.log(f"[ERREUR] {msg}")
        return {"accepted": False, "steps": self.steps}
    
    def _handle_accept(self):
        """Traite l'acceptation."""
        self.log("[OK] ACCEPT")
        return {"accepted": True, "steps": self.steps}
    
    def _handle_shift(self, act):
        """Traite un SHIFT."""
        j = int(act[1:])
        a = self.inp[self.i]
        self.log(f"SHIFT -> push state {j}, consume '{a}'")
        self.stack.append(j)
        self.i += 1
    
    def _handle_reduce(self, act):
        """Traite une REDUCE."""
        k = int(act[1:])
        rule = self.rules[k]
        A = rule["left"]
        rhs = rule["right"]
        
        self.log(f"REDUCE r{k}: {A} -> {' '.join(rhs)}")
        
        # Calculer la longueur à dépiler
        if len(rhs) == 1 and rhs[0] == self.empty:
            pop_len = 0
        else:
            pop_len = len(rhs)
        
        # Dépiler les états
        for _ in range(pop_len):
            if not self.stack:
                self.log("[ERREUR] Pile vide pendant reduce")
                raise RuntimeError("Stack underflow during reduce")
            self.stack.pop()
        
        # GOTO
        s2 = self.stack[-1]
        
        if A not in self.goto_table[s2] or self.goto_table[s2][A] == "":
            self.log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
            raise RuntimeError(f"GOTO[{s2}][{A}] not defined")
        
        t = self.goto_table[s2][A]
        self.log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
        self.stack.append(t)


def parse_with_table(word, table_result, start_state=0, empty="ε", debug=True):
    """
    Fonction générique pour parser avec une table ACTION/GOTO.
    
    Cette fonction est utilisée par tous les parseurs (LR(0), SLR, CLR, LALR).
    
    Args:
        word: liste de tokens
        table_result: dict avec "ACTION", "GOTO", "rules"
        start_state: état initial
        empty: symbole epsilon
        debug: afficher les étapes
        
    Returns:
        dict avec "accepted" et "steps"
    """
    parser = LRParser(word, table_result, start_state, empty, debug)
    return parser.parse()
