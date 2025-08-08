        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run4 = False
                status = "menu"
            elif event.key == pygame.K_RETURN:
                # Handle Enter key
                pass
            elif event.key == pygame.K_SPACE:
                # Handle Space key
                pass
            elif event.key == pygame.K_BACKSPACE:
                # Handle Backspace key
                pass
            elif event.key == pygame.K_TAB:
                # Handle Tab key
                pass
            elif event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                # Handle Ctrl key
                pass
            elif event.key == pygame.K_LALT or event.key == pygame.K_RALT:
                # Handle Alt key
                pass
            elif event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                # Handle Shift key
                pass
            elif event.key == pygame.K_UP:
                # Handle Up arrow key
                pass
            elif event.key == pygame.K_DOWN:
                # Handle Down arrow key
                pass
            elif event.key == pygame.K_LEFT:
                # Handle Left arrow key
                pass
            elif event.key == pygame.K_RIGHT:
                # Handle Right arrow key
                pass
            elif event.key in [pygame.K_a, pygame.K_b, pygame.K_c, pygame.K_d, pygame.K_e, pygame.K_f, pygame.K_g, 
                               pygame.K_h, pygame.K_i, pygame.K_j, pygame.K_k, pygame.K_l, pygame.K_m, pygame.K_n, 
                               pygame.K_o, pygame.K_p, pygame.K_q, pygame.K_r, pygame.K_s, pygame.K_t, pygame.K_u, 
                               pygame.K_v, pygame.K_w, pygame.K_x, pygame.K_y, pygame.K_z]:
                # Handle letter keys
                pass
            elif event.key in [pygame.K_0, pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, 
                               pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9]:
                # Handle number keys
                pass
            elif event.key in [pygame.K_F1, pygame.K_F2, pygame.K_F3, pygame.K_F4, pygame.K_F5, 
                               pygame.K_F6, pygame.K_F7, pygame.K_F8, pygame.K_F9, pygame.K_F10, 
                               pygame.K_F11, pygame.K_F12]:
                # Handle function keys
                pass