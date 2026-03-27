"""
Utils functions for freqent operations
"""

# ==================== HELPER FUNCTIONS ====================

async def send_embed(ctx, title, description, color=discord.Color.blue()):
    """Helper to send formatted embeds"""
    embed = discord.Embed(title=title, description=description, color=color)
    await ctx.send(embed=embed)

async def send_dm(user, content):
    """Send direct message to a user"""
    try:
        await user.send(content)
        return True
    except:
        return False

async def get_role_by_name(guild, role_name):
    """Find or create a role"""
    role = discord.utils.get(guild.roles, name=role_name)
    if not role:
        role = await guild.create_role(name=role_name)
    return role

async def assign_race_role(member, race_name, remove_old=True):
    """Assign race role to member and remove previous race roles"""
    # DATABASE INTEGRATION POINT: Fetch user's current race from database
    # current_race = await database.get_user_race(member.id)
    
    # Get all race roles (you might want to store these in a config)
    race_roles = ["Human", "Elf", "Dwarf", "Orc", "Hybrid"]  # Example races
    
    # Remove old race roles if requested
    if remove_old:
        for role_name in race_roles:
            role = discord.utils.get(member.roles, name=role_name)
            if role:
                await member.remove_roles(role)
    
    # Assign new race role
    new_role = await get_role_by_name(member.guild, race_name)
    await member.add_roles(new_role)
    
    # DATABASE INTEGRATION POINT: Update user's race in database
    # await database.update_user_race(member.id, race_name)
    
    return new_role

# ==================== Database FUNCTIONS ====================

