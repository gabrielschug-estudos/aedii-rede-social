# padrão aedlib 2.6

def social_exibir_ajuda():
  """[SOCIAL-26] Exibe o manual de uso e instruções da CLI."""
  print("Uso do Sistema da Rede Social:")
  print("  python py/main.py buscar <@usuario> [--json]")
  print("  python py/main.py sugerir <@usuario> <k> [--json]")
  print("  python py/main.py top-seguidos <k> [--json]")
  print("  python py/main.py top-curtidos <k> [--json]")  
  print("\n  python py/main.py ajuda")
  # ADD: OUTRAS FUNCIONALIDADES